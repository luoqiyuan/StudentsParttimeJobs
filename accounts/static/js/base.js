$("#btn1").click(function () {
    $(".alert-danger").addClass("show");
    window.setTimeout(function () {
        $(".alert-danger").removeClass("show");
    }, 1000); //显示的时间
})
$("#btn2").click(function () {
    $(".alert-success").addClass("show");
    window.setTimeout(function () {
        $(".alert-success").removeClass("show");
    }, 1000); //显示的时间
})


function handleClick(element) {
    let dialog_outter = document.querySelector(".dialog_outter")
    let dialog_wrapper = document.querySelector(".dialog_wrapper")
    let overlap = document.querySelector(".overlap")
    let forms = document.querySelectorAll('.dialog_wrapper>form')
    let current = document.querySelector(element)
    for (i = 0; i < forms.length; i++) {
        forms[i].style.display = "none";

    }


    current.style.display = 'block'
    overlap.style.display = "block";
    dialog_wrapper.style.display = 'block'


    console.log(123)
}

function closeDialog() {
    let dialog_outter = document.querySelector(".dialog_outter")
    let dialog_wrapper = document.querySelector(".dialog_wrapper")
    let overlap = document.querySelector(".overlap")
    overlap.style.display = "none";
    dialog_wrapper.style.display = 'none'
    let dialog = document.querySelector(".dialog_wrapper");
    // dialog.remove(1);
    console.log(1234)
}

function message(args) {
    let message_box = document.querySelector('.message_box')
    let dialog_wrapper = document.querySelector(".dialog_wrapper")
    let overlap = document.querySelector(".overlap")
    overlap.style.display = "block";
    message_box.style.display = 'block'
    alert(args)
}

// 回到顶部
$(document).ready(function () {
    $(window).scroll(function () {
        if ($(this).scrollTop() > 50) {
            $('#back-to-top').fadeIn();
        } else {
            $('#back-to-top').fadeOut();
        }
    });
// scroll body to 0px on click
    $('#back-to-top').click(function () {
        $('#back-to-top').tooltip('hide');
        $('body,html').animate({
            scrollTop: 0
        }, 800);
        return false;
    });

// $('#back-to-top').tooltip('show');

});


