const express = require("express");
require("dotenv").config();

const app = express();

app.use(express.json());


// HOME ROUTE

app.get("/", (req, res) => {

    res.json({

        project: "AIFleet",
        status: "ACTIVE",
        version: "1.0.0",
        AI: "ONLINE",
        message: "AI Incident Copilot is Running"

    });

});



// HEALTH ROUTE

app.get("/api/health", (req, res) => {

    res.json({

        status: "healthy",
        project: "AIFleet",
        version: "1.0.0",
        AI: "ACTIVE",
        message: "Everything is working properly."

    });

});



const PORT = process.env.PORT || 3000;


app.listen(PORT, () => {

    console.log(`Server running at http://localhost:${PORT}`);

});