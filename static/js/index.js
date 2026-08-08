// 搜索功能
document.querySelector('.search-button').addEventListener('click', function () {
    const query = document.querySelector('.search-input').value;
    alert('执行搜索: ' + query);
    // 这里可以添加实际的搜索逻辑
});

// 返回顶部按钮
window.addEventListener('scroll', function () {
    const backToTop = document.getElementById('backToTop');
    if (window.scrollY > 300) {
        backToTop.classList.add('show', 'd-block');
    } else {
        backToTop.classList.remove('show', 'd-block');
    }
});

document.getElementById('backToTop').addEventListener('click', function () {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
});