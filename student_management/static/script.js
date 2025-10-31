document.getElementById("studentForm").addEventListener("submit", async function(e) {
    e.preventDefault();


    const formData = new FormData(this);
    const data = new URLSearchParams(formData);


    await fetch("/add_student", {
        method: "POST",
        body: data
    });


    loadStudents();
});


async function loadStudents() {
    let response = await fetch("/students");
    let students = await response.json();


    let list = document.getElementById("studentList");
    list.innerHTML = "";
    students.forEach(s => {
        let li = document.createElement("li");
        li.textContent = `${s.id}. ${s.name} - Age: ${s.age}, Grade: ${s.grade}`;
        list.appendChild(li);
    });
}


loadStudents();