const API_BASE = "http://localhost:8000"; // 배포 시 실제 URL로 변경

const inputTextEl = document.getElementById("inputText");
const outputTextEl = document.getElementById("outputText");
const targetButtons = document.querySelectorAll(".target-btn");
const convertBtn = document.getElementById("convertBtn");
const copyBtn = document.getElementById("copyBtn");
const loadingIndicator = document.getElementById("loadingIndicator");
const statusMessageEl = document.getElementById("statusMessage");

let copyFeedbackTimer = null;

function setStatus(message, isError = false) {
    statusMessageEl.textContent = message;
    statusMessageEl.classList.toggle("is-error", isError);
}

function setLoading(isLoading) {
    loadingIndicator.hidden = !isLoading;
    convertBtn.disabled = isLoading;
    targetButtons.forEach((btn) => {
        btn.disabled = isLoading;
    });
}

function selectTarget(selectedButton) {
    targetButtons.forEach((btn) => {
        const isActive = btn === selectedButton;
        btn.classList.toggle("active", isActive);
        btn.setAttribute("aria-pressed", String(isActive));
    });
}

async function convertTone() {
    const text = inputTextEl.value.trim();
    const activeTargetBtn = document.querySelector(".target-btn.active");
    const targetAudience = activeTargetBtn?.dataset.target;

    if (!text) {
        setStatus("변환할 내용을 입력해주세요.", true);
        inputTextEl.focus();
        return;
    }

    if (!targetAudience) {
        setStatus("수신 대상을 선택해주세요.", true);
        return;
    }

    setStatus("");
    setLoading(true);
    copyBtn.disabled = true;

    try {
        const response = await fetch(`${API_BASE}/api/convert`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text, target_audience: targetAudience }),
        });

        let data = null;
        try {
            data = await response.json();
        } catch {
            data = null;
        }

        if (!response.ok) {
            const detail = typeof data?.detail === "string"
                ? data.detail
                : "변환 요청을 처리하지 못했습니다. 입력 내용을 확인하고 다시 시도해주세요.";
            setStatus(detail, true);
            return;
        }

        const convertedText = typeof data?.converted_text === "string" ? data.converted_text : "";
        outputTextEl.value = convertedText;
        setStatus(convertedText ? "말투 변환이 완료되었습니다." : "변환 결과가 비어 있습니다.");
    } catch {
        setStatus("서버에 연결하지 못했습니다. 백엔드 실행 상태를 확인하고 다시 시도해주세요.", true);
    } finally {
        setLoading(false);
        copyBtn.disabled = !outputTextEl.value;
    }
}

async function copyResult() {
    const resultText = outputTextEl.value;
    if (!resultText) {
        return;
    }

    try {
        await navigator.clipboard.writeText(resultText);
        copyBtn.textContent = "복사됨";
        setStatus("변환 결과를 클립보드에 복사했습니다.");

        if (copyFeedbackTimer) {
            clearTimeout(copyFeedbackTimer);
        }
        copyFeedbackTimer = setTimeout(() => {
            copyBtn.textContent = "복사하기";
        }, 1800);
    } catch {
        setStatus("클립보드 복사에 실패했습니다. 결과 창에서 직접 선택해 복사해주세요.", true);
    }
}

targetButtons.forEach((btn) => {
    btn.addEventListener("click", () => selectTarget(btn));
});

convertBtn.addEventListener("click", convertTone);
copyBtn.addEventListener("click", copyResult);
