// 页面加载完成后执行
document.addEventListener('DOMContentLoaded', function() {
    // 导航激活状态处理
    setActiveNav();
    
    // 滚动监听（可选功能）
    window.addEventListener('scroll', handleScroll);
});

// 设置当前页面导航激活状态
function setActiveNav() {
    const currentUrl = window.location.pathname;
    const navLinks = document.querySelectorAll('.category-list a, .user-actions a');
    
    navLinks.forEach(link => {
        // 移除所有激活状态
        link.classList.remove('active');
        
        // 给当前页面链接添加激活状态
        if (link.getAttribute('href') === currentUrl) {
            link.classList.add('active');
        }
    });
}

// 滚动处理函数（可根据需求扩展）
function handleScroll() {
    const topBar = document.querySelector('.top-bar');
    if (window.scrollY > 50) {
        topBar.style.boxShadow = '0 2px 4px rgba(0,0,0,0.1)';
    } else {
        topBar.style.boxShadow = 'none';
    }
}

// 通用提示框函数（供子页面调用）
function showMessage(text, isError = false) {
    // 创建提示框元素
    const message = document.createElement('div');
    message.textContent = text;
    message.style.position = 'fixed';
    message.style.top = '20px';
    message.style.left = '50%';
    message.style.transform = 'translateX(-50%)';
    message.style.padding = '0.8rem 1.5rem';
    message.style.borderRadius = '4px';
    message.style.color = 'white';
    message.style.zIndex = '1000';
    message.style.backgroundColor = isError ? '#e74c3c' : '#2ecc71';
    message.style.boxShadow = '0 2px 10px rgba(0,0,0,0.2)';
    
    // 添加到页面
    document.body.appendChild(message);
    
    // 3秒后自动移除
    setTimeout(() => {
        message.style.opacity = '0';
        message.style.transition = 'opacity 0.3s';
        setTimeout(() => message.remove(), 300);
    }, 3000);
}