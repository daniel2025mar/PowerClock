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

/* =====================================================
   DATA ATUAL
===================================================== */

function atualizarData() {

    const elementoData = document.getElementById("currentDate");

    if (!elementoData) return;

    const agora = new Date();

    const opcoes = {
        weekday: "long",
        day: "2-digit",
        month: "long",
        year: "numeric"
    };

    const dataFormatada = agora.toLocaleDateString(
        "pt-BR",
        opcoes
    );

    elementoData.textContent =
        dataFormatada.charAt(0).toUpperCase() +
        dataFormatada.slice(1);
}


/* =====================================================
   INICIALIZAÇÃO
===================================================== */

atualizarData();