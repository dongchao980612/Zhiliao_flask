
function bindEmailCodeClick() {
    $("#getCodeBtn").click(function (event) {
        event.preventDefault();

         // 
        let email = $("#email").val();
        let emailReg = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;

       if (!emailReg.test(email)) {
            alert('请输入有效的邮箱地址');
            return;
        }

        let = countdown = 6;
        getCodeBtn.disabled = true;
        getCodeBtn.textContent = `重新发送(${countdown}s)`;


                
        // 倒计时定时器
        let timer = setInterval(() => {
            countdown--;
            if (countdown <= 0) {
                clearInterval(timer);
                getCodeBtn.disabled = false;
                getCodeBtn.textContent = '获取验证码';
            } else {
                getCodeBtn.textContent = `重新发送(${countdown}s)`;
            }
        }, 1000);

    });
}

$(function () {
    bindEmailCodeClick()
})