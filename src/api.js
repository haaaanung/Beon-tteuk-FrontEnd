// src/api.js
export async function sendToGemini(text, files) {
  const formData = new FormData();
  if (text) formData.append("text", text);

  files.forEach((file) => formData.append("files", file));

  try {
    const res = await fetch("http://localhost:5000/api/process", {
      method: "POST",
      body: formData,
    });

    if (!res.ok) throw new Error("서버 응답 에러");

    const data = await res.json();
    return data.result;
  } catch (err) {
    console.error(err);
    return "서버 처리 중 오류가 발생했습니다.";
  }
}
