/* 沈阳鼎资科技 - 站点交互脚本
   仅负责：移动端导航、进入视口淡入、页脚年份、静态表单投递兜底。
   正文内容全部写在 HTML 中，脚本不影响搜索引擎抓取。 */
(function () {
  'use strict';

  var PLACEHOLDER = 'YOUR_FORMSPREE_ID';
  var MAIL_TO = '9000233@qq.com';

  /* 1. 移动端导航开合 */
  var toggle = document.getElementById('navToggle');
  var panel = document.getElementById('mobileNav');

  function closeNav() {
    if (!panel || !toggle) return;
    panel.classList.add('hidden');
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', '展开导航菜单');
  }

  if (toggle && panel) {
    toggle.addEventListener('click', function () {
      var isHidden = panel.classList.toggle('hidden') === true;
      toggle.setAttribute('aria-expanded', isHidden ? 'false' : 'true');
      toggle.setAttribute('aria-label', isHidden ? '展开导航菜单' : '收起导航菜单');
    });

    panel.addEventListener('click', function (event) {
      if (event.target && event.target.tagName === 'A') closeNav();
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') closeNav();
    });
  }

  /* 2. 进入视口时淡入（动画克制，只出现一次） */
  var revealItems = [].slice.call(document.querySelectorAll('.dz-reveal'));

  if (revealItems.length) {
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-in');
            io.unobserve(entry.target);
          }
        });
      }, { rootMargin: '0px 0px -6% 0px', threshold: 0.12 });

      revealItems.forEach(function (el) { io.observe(el); });
    } else {
      revealItems.forEach(function (el) { el.classList.add('is-in'); });
    }
  }

  /* 3. 页脚年份 */
  var year = document.getElementById('year');
  if (year) year.textContent = String(new Date().getFullYear());

  /* 4. 联系表单：第三方静态表单投递；未配置 Formspree ID 时转为邮件草稿
      站点无后端、无数据库，模型接口相关能力一概不涉及。 */
  var form = document.getElementById('contactForm');

  function fieldText(name, label) {
    var el = form.querySelector('[name="' + name + '"]');
    var value = el ? String(el.value).trim() : '';
    return label + '：' + (value || '未填写');
  }

  if (form) {
    var statusEl = document.getElementById('formStatus');

    form.addEventListener('submit', function (event) {
      if (!form.reportValidity()) {
        event.preventDefault();
        return;
      }

      var action = form.getAttribute('action') || '';

      if (action.indexOf(PLACEHOLDER) !== -1) {
        event.preventDefault();

        var nameEl = form.querySelector('[name="name"]');
        var topicEl = form.querySelector('[name="topic"]');
        var subject = '官网咨询 - ' + ((topicEl && topicEl.value) || '企业 AI 服务');
        var body = [
          fieldText('name', '联系人'),
          fieldText('company', '公司 / 单位'),
          fieldText('phone', '联系电话'),
          fieldText('email', '邮箱'),
          fieldText('topic', '咨询类型'),
          '',
          fieldText('message', '需求说明')
        ].join('\n');

        window.location.href =
          'mailto:' + MAIL_TO +
          '?subject=' + encodeURIComponent(subject + ' - ' + ((nameEl && nameEl.value) || '未署名')) +
          '&body=' + encodeURIComponent(body);

        if (statusEl) {
          statusEl.textContent = '表单服务尚未配置，已为你打开邮件草稿；若邮件客户端未弹出，请直接发送需求至 ' + MAIL_TO + ' 或致电 15940105440。';
        }
      } else if (statusEl) {
        statusEl.textContent = '正在提交，请稍候…';
      }
    });
  }
})();
