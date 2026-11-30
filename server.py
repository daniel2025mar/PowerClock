
const http = require("http");
const fs = require("fs");
const path = require("path");
const { exec } = require("child_process");

const PORT = 5500;
const HOST = "127.0.0.1";

const pastaProjeto = __dirname;

const tiposMime = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".svg": "image/svg+xml",
    ".ico": "image/x-icon",
    ".webp": "image/webp"
};

const servidor = http.createServer((req, res) => {

    let caminhoURL = decodeURIComponent(req.url.split("?")[0]);

    // Rota principal
    if (caminhoURL === "/" || caminhoURL === "/index") {
        caminhoURL = "/index.html";
    }

    const arquivo = path.resolve(
        pastaProjeto,
        "." + caminhoURL
    );

    // Impede acesso fora da pasta do projeto
    if (!arquivo.startsWith(pastaProjeto + path.sep) &&
        arquivo !== path.join(pastaProjeto, "index.html")) {

        res.writeHead(403);
        res.end("Acesso negado");
        return;
    }

    fs.readFile(arquivo, (erro, conteudo) => {

        if (erro) {

            res.writeHead(404, {
                "Content-Type": "text/plain; charset=utf-8"
            });

            res.end("404 - Arquivo não encontrado");
            return;
        }

        const extensao = path.extname(arquivo);

        const tipo = tiposMime[extensao] ||
                    "application/octet-stream";

        res.writeHead(200, {
            "Content-Type": tipo,
            "Cache-Control": "no-cache"
        });

        res.end(conteudo);

    });

});

servidor.listen(PORT, HOST, () => {

    const endereco = `http://${HOST}:${PORT}/index`;

    console.log("");
    console.log("======================================");
    console.log("          POWERCLOCK");
    console.log("======================================");
    console.log("");
    console.log("Servidor iniciado com sucesso!");
    console.log("");
    console.log(`Endereço: ${endereco}`);
    console.log("");
    console.log("Pressione CTRL + C para encerrar.");
    console.log("");

    // Abre automaticamente no navegador padrão
    exec(`start "" "${endereco}"`);

});