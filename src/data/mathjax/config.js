window.MathJax = {
  tex: {
    inlineMath: [['\\(', '\\)'], ['$', '$']],
    displayMath: [['\\[', '\\]'], ['$$', '$$']],
    packages: ['base', 'ams', 'newcommand', 'noundefined'],
    processEscapes: true,
    maxBuffer: 10240,
    maxMacros: 1000
  },
  svg: {fontCache: 'local'},
  options: {enableMenu: false}
};
