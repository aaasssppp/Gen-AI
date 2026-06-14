async function sendMessage(){

const input =
document.getElementById("message");

const chatBox =
document.getElementById("chat-box");

const text = input.value;

if(!text) return;

chatBox.innerHTML +=
`<div class="user">${text}</div>`;

input.value = "";

const response = await fetch(
"/chat",
{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
message:text
})
}
);

const data =
await response.json();

chatBox.innerHTML +=
`<div class="bot">
${data.response}
</div>`;

chatBox.scrollTop =
chatBox.scrollHeight;
}
