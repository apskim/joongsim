const btn = document.getElementById('scan-btn');

async function rescan() {
  btn.disabled = true;
  btn.textContent = '스캔 중...';
  try {
    const response = await fetch('/api/scan', { method: 'POST' });
    if (!response.ok) {
      throw new Error('scan failed');
    }
    window.location.reload();
  } catch (error) {
    alert('스캔 실패: 서버 로그를 확인하세요.');
    console.error(error);
  } finally {
    btn.disabled = false;
    btn.textContent = '폴더 다시 스캔';
  }
}

btn?.addEventListener('click', rescan);
