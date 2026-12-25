/* محاكي امتحان CMA — ١٠٠ سؤال في ٣ ساعات + مجموعة CBQ في ساعة + شرط ٥٠٪ */
(function () {
  var MCQ_COUNT = 100, MCQ_SECONDS = 180 * 60, CBQ_SECONDS = 60 * 60;
  var state = { part: null, mcq: [], answers: {}, started: 0, left: 0, timer: null, mcqScore: null, cbqSet: null, cbqAnswers: {}, cbqMarks: null };

  function L() { return document.documentElement.lang === 'en' ? 'en' : 'ar'; }
  function t(ar, en) { return L() === 'en' ? en : ar; }
  function el(id) { return document.getElementById(id); }
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
  function fmt(s) { var m = Math.floor(s / 60), x = s % 60; return (m < 10 ? '0' : '') + m + ':' + (x < 10 ? '0' : '') + x; }
  function bank(part) { return part === 1 ? (window.BANK_P1 || []) : (window.BANK_P2 || []); }

  function startTimer(seconds, onEnd) {
    clearInterval(state.timer);
    state.left = seconds;
    el('clock').textContent = fmt(state.left);
    state.timer = setInterval(function () {
      state.left--;
      el('clock').textContent = fmt(Math.max(0, state.left));
      if (state.left <= 0) { clearInterval(state.timer); onEnd(); }
    }, 1000);
  }

  function begin(part) {
    state.part = part;
    state.answers = {};
    state.mcqScore = null;
    state.cbqMarks = null;
    var all = bank(part).slice();
    state.mcq = shuffle(all).slice(0, Math.min(MCQ_COUNT, all.length));
    el('start').style.display = 'none';
    el('mcqWrap').style.display = 'block';
    el('cbqWrap').style.display = 'none';
    el('result').style.display = 'none';
    el('partLabel').textContent = t('الجزء ' + part, 'Part ' + part);
    renderMcq();
    startTimer(MCQ_SECONDS, function () { finishMcq(true); });
    window.scrollTo(0, 0);
  }

  function renderMcq() {
    var box = el('mcqList');
    box.innerHTML = '';
    state.mcq.forEach(function (q, i) {
      var d = document.createElement('div');
      d.className = 'simq';
      var opts = q.options_ar.map(function (_, k) {
        var oar = q.options_ar[k], oen = q.options_en[k];
        return '<label class="simo"><input type="radio" name="q' + i + '" value="' + k + '" data-i="' + i + '"> ' +
          '<span class="ar">' + oar + '</span><span class="en">' + oen + '</span></label>';
      }).join('');
      d.innerHTML = '<div class="simqn">' + (i + 1) + '. <span class="ar">' + q.question_ar + '</span><span class="en">' + q.question_en + '</span></div>' + opts;
      box.appendChild(d);
    });
    box.addEventListener('change', function (e) {
      if (e.target && e.target.name) { state.answers[e.target.getAttribute('data-i')] = parseInt(e.target.value, 10); }
    });
    el('progress').textContent = t('٠ من ' + state.mcq.length + ' تمت الإجابة', '0 of ' + state.mcq.length + ' answered');
  }

  function finishMcq(byTimer) {
    clearInterval(state.timer);
    var correct = 0;
    state.mcq.forEach(function (q, i) { if (state.answers[i] === q.answer_index) { correct++; } });
    state.mcqScore = { correct: correct, total: state.mcq.length, pct: Math.round(correct / state.mcq.length * 100) };
    el('mcqWrap').style.display = 'none';
    var passed = state.mcqScore.pct >= 50;
    var r = el('result');
    r.style.display = 'block';
    r.innerHTML = '<h2><span class="ar">نتيجة القسم الأول</span><span class="en">Section one result</span></h2>' +
      '<p class="simbig">' + state.mcqScore.correct + ' / ' + state.mcqScore.total + ' — ' + state.mcqScore.pct + '%</p>' +
      (byTimer ? '<p class="simnote">' + t('انتهى الوقت.', 'Time is up.') + '</p>' : '') +
      (passed
        ? '<p class="simok">' + t('عدّيت شرط الـ٥٠٪، فقسم CBQ مفتوح.', 'You passed the 50% gate, so the CBQ section is open.') + '</p>' +
          '<button class="simb" id="goCbq">' + t('ابدأ قسم CBQ — ساعة واحدة', 'Start the CBQ section — one hour') + '</button>'
        : '<p class="simno">' + t('أقل من ٥٠٪: في الامتحان الحقيقي قسم CBQ ما بيفتحش. راجع المواضيع اللي غلطت فيها تحت.', 'Below 50%: in the real exam the CBQ section would not unlock. Review the topics you missed below.') + '</p>');
    r.innerHTML += wrongList();
    if (passed) { el('goCbq').onclick = startCbq; }
    window.scrollTo(0, 0);
  }

  function wrongList() {
    var byTopic = {};
    state.mcq.forEach(function (q, i) {
      if (state.answers[i] !== q.answer_index) {
        var k = q.topic_no;
        byTopic[k] = byTopic[k] || { n: 0, ar: q.topic_ar, en: q.topic_en };
        byTopic[k].n++;
      }
    });
    var keys = Object.keys(byTopic);
    if (!keys.length) { return '<p class="simok">' + t('مفيش أخطاء.', 'No mistakes.') + '</p>'; }
    var rows = keys.map(function (k) {
      var o = byTopic[k];
      return '<li><a href="' + k + '.html">' + k + '</a> — <span class="ar">' + o.ar + '</span><span class="en">' + o.en + '</span> (' + o.n + ')</li>';
    }).join('');
    return '<h3>' + t('مواضيع تحتاج مراجعة', 'Topics to review') + '</h3><ul class="simlist">' + rows + '</ul>';
  }

  function startCbq() {
    var sets = (window.CMA_CBQ || {})[String(state.part)] || [];
    state.cbqSet = sets[Math.floor(Math.random() * sets.length)];
    state.cbqAnswers = {};
    el('result').style.display = 'none';
    el('cbqWrap').style.display = 'block';
    renderCbq();
    startTimer(CBQ_SECONDS, function () { finishCbq(true); });
    window.scrollTo(0, 0);
  }

  function renderCbq() {
    var s = state.cbqSet, box = el('cbqBody');
    var qs = s.questions.map(function (q, i) {
      return '<div class="simq"><div class="simqn">' + (i + 1) + '. <span class="ar">' + q.q_ar + '</span><span class="en">' + q.q_en + '</span>' +
        ' <span class="simmk">(' + q.marks + ')</span></div>' +
        '<div class="simtype"><span class="ar">' + q.type_ar + '</span><span class="en">' + q.type_en + '</span></div>' +
        '<textarea class="simta" data-i="' + i + '" rows="4" placeholder="' + t('اكتب إجابتك هنا', 'Write your answer here') + '"></textarea></div>';
    }).join('');
    box.innerHTML = '<h2><span class="ar">' + s.title_ar + '</span><span class="en">' + s.title_en + '</span></h2>' +
      '<div class="simcase"><p class="ar">' + s.case_ar + '</p><p class="en">' + s.case_en + '</p></div>' + qs +
      '<button class="simb" id="endCbq">' + t('أنهي القسم الثاني واعرض نموذج الإجابة', 'Finish section two and show the model answers') + '</button>';
    box.addEventListener('input', function (e) { if (e.target && e.target.classList.contains('simta')) { state.cbqAnswers[e.target.getAttribute('data-i')] = e.target.value; } });
    el('endCbq').onclick = function () { finishCbq(false); };
  }

  function finishCbq(byTimer) {
    clearInterval(state.timer);
    el('cbqWrap').style.display = 'none';
    var s = state.cbqSet, r = el('result');
    r.style.display = 'block';
    var model = s.questions.map(function (q, i) {
      var ar = q.a_ar.map(function (x) { return '<li>' + x + '</li>'; }).join('');
      var en = q.a_en.map(function (x) { return '<li>' + x + '</li>'; }).join('');
      return '<div class="simq"><div class="simqn">' + (i + 1) + '. <span class="simmk">(' + q.marks + ')</span></div>' +
        '<div class="simtype">' + t('إجابتك', 'Your answer') + '</div><pre class="simans">' + (state.cbqAnswers[i] || t('(فارغ)', '(blank)')) + '</pre>' +
        '<div class="simtype">' + t('نموذج الإجابة', 'Model answer') + '</div><ul class="ar">' + ar + '</ul><ul class="en">' + en + '</ul></div>';
    }).join('');
    r.innerHTML = '<h2><span class="ar">النتيجة النهائية</span><span class="en">Final result</span></h2>' +
      '<p class="simbig">' + t('القسم الأول', 'Section one') + ': ' + state.mcqScore.correct + '/' + state.mcqScore.total + ' — ' + state.mcqScore.pct + '%</p>' +
      (byTimer ? '<p class="simnote">' + t('انتهى وقت قسم CBQ.', 'The CBQ time is up.') + '</p>' : '') +
      '<p>' + t('قدّر درجتك في قسم CBQ من ' + s.marks + ' بعد مقارنة إجابتك بالنموذج:', 'Score your CBQ section out of ' + s.marks + ' after comparing with the model:') + '</p>' +
      '<p><input id="cbqMarks" class="simin" type="number" min="0" max="' + s.marks + '" step="1"> <button class="simb" id="calcTotal">' + t('احسب', 'Calculate') + '</button></p>' +
      '<div id="totalOut"></div>' + model;
    el('calcTotal').onclick = function () {
      var v = Math.max(0, Math.min(s.marks, parseInt(el('cbqMarks').value || '0', 10)));
      state.cbqMarks = v;
      var gate = state.mcqScore.pct >= 50;
      el('totalOut').innerHTML = '<p class="simbig">' + t('الإجمالي', 'Total') + ': ' + state.mcqScore.correct + ' + ' + v + ' = ' + (state.mcqScore.correct + v) + ' / ' + (state.mcqScore.total + s.marks) + '</p>' +
        '<p class="' + (gate ? 'simok' : 'simno') + '">' + (gate
          ? t('عدّيت شرط الـ٥٠٪ في القسم الأول. استهدف ٧٢٪ في المجموع قبل الامتحان الحقيقي.', 'You cleared the 50% gate on section one. Aim for 72% overall before the real exam.')
          : t('شرط الـ٥٠٪ غير محقق، والامتحان الحقيقي ما بيفتحش قسم CBQ في الحالة دي.', 'The 50% gate is not met, and the real exam would not open the CBQ section.')) + '</p>';
    };
    window.scrollTo(0, 0);
  }

  document.addEventListener('DOMContentLoaded', function () {
    el('p1').onclick = function () { begin(1); };
    el('p2').onclick = function () { begin(2); };
    el('endMcq').onclick = function () {
      var answered = Object.keys(state.answers).length;
      if (answered < state.mcq.length && !confirm(t('فيه ' + (state.mcq.length - answered) + ' سؤال بدون إجابة. تأكد من الإنهاء؟', (state.mcq.length - answered) + ' questions are unanswered. Finish anyway?'))) { return; }
      finishMcq(false);
    };
    var list = el('mcqList');
    list.addEventListener('change', function () {
      var answered = Object.keys(state.answers).length;
      el('progress').textContent = t(answered + ' من ' + state.mcq.length + ' تمت الإجابة', answered + ' of ' + state.mcq.length + ' answered');
    });
    if (location.hash === '#p1') { begin(1); }
    if (location.hash === '#p2') { begin(2); }
    var lg = document.getElementById('lg');
    if (lg) { lg.addEventListener('click', function () { setTimeout(function () { if (state.mcq.length) { el('partLabel').textContent = t('الجزء ' + state.part, 'Part ' + state.part); } }, 0); }); }
  });
})();
