async function makeRequest(url, method = 'GET', body = null) {
    let headers = {};
    if (method !== 'GET') {
        const csrfToken = await getCookie('csrftoken');
        headers['X-CSRFToken'] = csrfToken;
    }

    let requestOptions = {
        "method": method,
        "headers": headers,
    }
    if (body) {
        requestOptions["body"] = body;
    }


    let response = await fetch(url, requestOptions)
    if (response.ok) {
        return await response.json();
    } else {
        let error = await response.json()
        throw new Error(error.message)
    }
}

// async function onClick(event) {
//     event.preventDefault();
//     let a = event.target;
//     let url = a.href;
//     let buttonText = a.innerText;
//     let method = 'POST';
//     if (buttonText === 'Дизлайк') {
//         method = 'DELETE';
//     }
//     let response = await makeRequest(url, method);
//     let span = a.parentElement.getElementsByTagName("span")[0];
//     span.innerText = response.likes_count;
//     a.innerText = buttonText === 'Дизлайк' ? "Лайк" : "Дизлайк"
// }
//
function onLoad() {

    let form = document.getElementById("myForm");
    form.addEventListener("submit", async function (event) {
        event.preventDefault();
        let inputFirst = event.target.children[0];
        let valueFirst = inputFirst.value;
        let url = event.submitter.dataset.url;

        let inputSecond = event.target.children[1];
        let valueSecond = inputSecond.value;
        let data = [{"A": valueFirst, "B": valueSecond}]
        let response = await makeRequest(url, "POST", JSON.stringify(data));
        let result = document.getElementsByTagName('h1')[0]
        console.log(response.error.message)

        if (response.error) {
            result.innerText = response.error;
            result.style.color = "red";
        } else {
            result.innerText = response.answer;
            result.style.color = "green";
        }
    })
}

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}


window.addEventListener("load", onLoad)