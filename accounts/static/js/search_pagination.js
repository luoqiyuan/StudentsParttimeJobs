// 用于搜索后url翻页异常

$(document).ready(function () {
    var urls = window.location.href;
    var params = urls.split('?');
    var param_list = params[1].split('&');
    var url = '';
    for (var i = 0; i < param_list.length; i++) {
        if (param_list[i].indexOf('page') == 0) {
            continue;
        } else {
            url += '&' + param_list[i];
        }
    }


    var pages = document.querySelectorAll(".pagination a");

    for (var i = 0; i < pages.length; i++) {
        pages[i].href += url;
        // console.log(pages[i].href, i, 'ffff')
    }
});