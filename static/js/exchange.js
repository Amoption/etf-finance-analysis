window.addEventListener('DOMContentLoaded', () => {
    const loader = document.querySelector('.loader');
    // 初始显示加载动画
    loader.style.display = 'block';

    // 模拟3秒加载时间
    setTimeout(() => {
        loader.style.display = 'none';
    }, 3000);
});