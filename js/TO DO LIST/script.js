var ul = document.getElementById("container");
var input = document.getElementById("input");

document.getElementById("addbtn").addEventListener("click",add);
function add() {
    
    if(input.value!==""){
        let list = document.createElement("li");
        //list.innerHTML=localstorage.getItem("value");
        //localStorage.setItem('value',input.value);
        list.innerHTML = `
            <span class="task-text">${input.value}</span>
            <button onclick="editItem(event)">Edit</button>
            <button id="read" onclick="markAsRead(event)">Mark as Read</button>
            <button id="unread" onclick="markAsunRead(event)">Mark as unRead</button>
            <button  onclick="deleteItem(event)">Delete</button>
        `;
        ul.append(list);
        list.querySelector("#unread").style.display="none"; 
        input.value=""
    }
    else{
        alert("Enter Some Task");
    }
}
function deleteItem(event){
    event.target.parentElement.remove();
}
function editItem(event) {
    var taskText = event.target.parentElement.querySelector(".task-text");
    var newText = prompt("Edit your task:", taskText.innerText);
    if (newText !== null && newText.trim() !== "") {
        taskText.innerText = newText;
    }
}
//document.getElementById("rbtn").addEventListener ("click",markAsRead(event)); 
function markAsRead(event) {
    var marktaskText = event.target.parentElement.querySelector(".task-text");
    event.target.parentElement.querySelector("#read").style.display="none";
    event.target.parentElement.querySelector("#unread").style.display="block";
    marktaskText.style.fontWeight="bold";
    marktaskText.style.color = "green";
}
function markAsunRead(event) {
    var unmarktaskText = event.target.parentElement.querySelector(".task-text");
    event.target.parentElement.querySelector("#read").style.display="block";
    event.target.parentElement.querySelector("#unread").style.display="none";
    unmarktaskText.style.fontWeight="normal";
    unmarktaskText.style.color = "black";   

}


 
 