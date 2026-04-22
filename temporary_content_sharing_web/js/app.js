// 显示提示
function showToast(msg) {
    let toast = document.getElementById('toast');
    if (!toast) {
        toast = document.createElement('div');
        toast.id = 'toast';
        toast.className = 'toast';
        document.body.appendChild(toast);
    }
    toast.textContent = msg;
    toast.classList.add('show');
    setTimeout(() => {
        toast.classList.remove('show');
    }, 1500);
}

// 复制
function copyToClipboard(text) {
    if (!text) return showToast("无内容可复制");
    navigator.clipboard.writeText(text).then(() => {
        showToast("复制成功");
    }).catch(() => {
        showToast("复制失败");
    });
}

// 显示结果
function showResult(dom, html, success) {
    dom.innerHTML = html;
    dom.style.color = success ? "#000" : "#d32f2f";
}

// 查询
async function doQuery() {
    const pwd = document.getElementById("pwd").value.trim();
    const dom = document.getElementById("result-query");

    if (!pwd || pwd.length !== 4) {
        showResult(dom, "请输入4位口令", false);
        return;
    }

    showResult(dom, "查询中...", true);
    const res = await queryContent(pwd);

    if (res.code === 200) {
        const data = res.data || {};
        const content = data.content || "";
        const queryCount = data.query_count || 0;
        const expireTime = data.expire_time || "未知";

        showResult(dom, `
            文本：<button onclick="copyToClipboard(\`${content}\`)">复制文本</button><br>
            ${content}<br><br>
            查询次数：${queryCount}<br>
            过期：${expireTime}
        `, true);
    } else {
        showResult(dom, "失败：" + res.msg, false);
    }
}

// 生成
async function doGenerate() {
    const text = document.getElementById("content").value.trim();
    const dom = document.getElementById("result-generate");

    if (!text) {
        showResult(dom, "请输入内容", false);
        return;
    }

    showResult(dom, "生成中...", true);
    const res = await generateContent(text);

    if (res.code === 200) {
        const data = res.data || {};
        const token = data.token || "无";
        const link = data.query_link || "无";
        const expire = data.expire_time || "未知";
        const tips = data.tips || "";

        showResult(dom, `
            口令：${token} <button onclick="copyToClipboard('${token}')">复制</button><br>
            链接：${link} <button onclick="copyToClipboard('${link}')">复制</button><br>
            过期：${expire}<br>
            ${tips}
        `, true);
        document.getElementById("content").value = "";
    } else {
        showResult(dom, "失败：" + res.msg, false);
    }
}