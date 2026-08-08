// 增强加载状态控制
const loader = document.querySelector('.loader');
const loadingText = document.querySelector('.loading-text');

document.getElementById('predict-link').addEventListener('click', function(e) {
    e.preventDefault();
    loader.style.display = 'block';
    loadingText.style.display = 'block';

    // 添加延时确保加载动画可见
    setTimeout(() => {
        window.location.href = this.href;
    }, 500);
});

// 页面加载完成后隐藏加载动画
window.addEventListener('load', () => {
    loader.style.display = 'none';
    loadingText.style.display = 'none';
});