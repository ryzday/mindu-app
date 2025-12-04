document.addEventListener('DOMContentLoaded', () => {
    let selectedMood = null;

    // Pilih mood
    document.querySelectorAll('.mood-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('.mood-btn').forEach(b => b.style.background = '#e0e0ff');
            btn.style.background = '#6a5acd';
            btn.style.color = 'white';
            selectedMood = btn.dataset.mood;
        });
    });

    // Simpan mood
    document.getElementById('save-btn').addEventListener('click', () => {
        if (!selectedMood) {
            alert('Pilih mood dulu!');
            return;
        }
        const note = document.getElementById('note').value;

        fetch('/save_mood', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ mood: selectedMood, note: note })
        })
        .then(res => res.json())
        .then(data => {
            if (data.success) {
                alert('Mood hari ini berhasil disimpan! 💖');
                window.location.href = '/journal';
            }
        })
        .catch(err => {
            console.error(err);
            alert('Gagal menyimpan. Coba lagi.');
        });
    });
});