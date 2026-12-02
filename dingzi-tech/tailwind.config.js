/**
 * 沈阳鼎资科技 — Tailwind 配置
 * 说明：仓库内已附带编译好的 assets/css/tailwind.css（生产可直接部署，零构建）。
 * 若你修改了 HTML 中的类名，本地重新生成：npx -y tailwindcss@3.4.17 -o assets/css/tailwind.css --minify
 */
module.exports = {
  content: ['./*.html', './assets/js/*.js'],
  theme: {
    extend: {
      colors: {
        ink: {
          950: '#070C14',
          900: '#0B1220',
          850: '#0E1728',
          800: '#121C30',
          700: '#1A2740',
          600: '#24334F'
        },
        mist: {
          100: '#E8EEF7',
          200: '#CBD6E6',
          300: '#AEBBCF',
          500: '#8B99AF',
          600: '#6C7A91'
        },
        brand: {
          200: '#B9D2FF',
          300: '#8FB6FF',
          400: '#5B94F5',
          500: '#3B79E0',
          600: '#2A5CB8'
        }
      },
      fontFamily: {
        sans: [
          '-apple-system',
          'BlinkMacSystemFont',
          'PingFang SC',
          'Microsoft YaHei',
          'Noto Sans SC',
          'Segoe UI',
          'Roboto',
          'sans-serif'
        ],
        mono: ['SFMono-Regular', 'Menlo', 'Consolas', 'monospace']
      },
      maxWidth: {
        site: '76rem'
      },
      boxShadow: {
        card: '0 1px 0 rgba(255,255,255,.04), 0 12px 32px -18px rgba(0,0,0,.75)',
        glow: '0 0 0 1px rgba(91,148,245,.25), 0 18px 48px -24px rgba(59,121,224,.55)'
      },
      borderRadius: {
        xl2: '1.125rem'
      }
    }
  },
  plugins: []
};
