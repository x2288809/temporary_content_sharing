const API_BASE = "http://127.0.0.1:5000/api";

// 查询
async function queryContent(password) {
    try {
        const res = await fetch(API_BASE + "/query", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ token: password })
        });
        return await res.json();
    } catch (e) {
        return { code: 500, msg: "网络错误 / 后端未启动" };
    }
}

// 生成
async function generateContent(text) {
    try {
        const res = await fetch(API_BASE + "/generate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ content: text })
        });
        return await res.json();
    } catch (e) {
        return { code: 500, msg: "网络错误 / 后端未启动" };
    }
}