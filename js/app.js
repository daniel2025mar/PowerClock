/* =====================================================
   RELÓGIO DIGITAL - POWERCLOCK
===================================================== */

function atualizarRelogio() {

    const elementoHora = document.getElementById("currentTime");

    if (!elementoHora) {
        return;
    }

    const agora = new Date();

    const horas = String(agora.getHours()).padStart(2, "0");
    const minutos = String(agora.getMinutes()).padStart(2, "0");
    const segundos = String(agora.getSeconds()).padStart(2, "0");

    elementoHora.textContent = `${horas}:${minutos}:${segundos}`;
}


/* =====================================================
   INICIAR RELÓGIO
===================================================== */

atualizarRelogio();

setInterval(atualizarRelogio, 1000);