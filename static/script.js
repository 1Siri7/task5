async function loadMembers(){

    const response =
        await fetch("/members");

    const members =
        await response.json();

    let html = "";

    members.forEach(member => {

        const status =
            member[2] === 1
            ? "Available"
            : "Unavailable";

        const color =
            member[2] === 1
            ? "green"
            : "red";

        html += `
        <div class="card">

            <div>
                <h3>${member[1]}</h3>

                <p style="color:${color}">
                    ${status}
                </p>
            </div>

            <label class="switch">
                <input
                    type="checkbox"
                    ${member[2] ? "checked" : ""}
                    onchange="toggleUser(${member[0]})">

                <span class="slider"></span>
            </label>

        </div>
        `;
    });

    document.getElementById(
        "teamList"
    ).innerHTML = html;
}

async function toggleUser(id){

    await fetch(`/toggle/${id}`,{
        method:"POST"
    });

    loadMembers();
}

loadMembers();