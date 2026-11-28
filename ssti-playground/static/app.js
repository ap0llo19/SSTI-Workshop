"use strict";

document.getElementById("clear").addEventListener("click", () => {
  document.getElementById("template").value = "";
  document.getElementById("output").value = "";
  document.getElementById("template").focus();
});
