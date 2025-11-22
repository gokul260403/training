// function appendValue(value) {
//       document.getElementById('display').value+= value;
   
// }
// function clearDisplay() {
//       document.getElementById('display').value = '';
// }
// function calculateResult() {
     
//       document.getElementById('display').value = eval(document.getElementById('display').value);
    
// }

 
 
function appendValue(element) {
      document.getElementById('display').value+= element.textContent;
}
 
document.getElementById("clear").addEventListener("click",() => {
      document.getElementById('display').value = '';
})
function calculateResult() {
      document.getElementById('display').value = eval(document.getElementById('display').value);
}
