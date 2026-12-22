/* ==================================================
   SMARTBAKO - MENCEGAH KIRIM GANDA
   Saat koneksi lambat, tombol yang diklik berulang dapat
   membuat data dobel. Setelah form POST dikirim satu kali,
   kiriman berikutnya ditolak dan tombolnya dikunci.
   ================================================== */

(function () {
    'use strict';

    function tombolKirim(form) {
        return form.querySelectorAll('button[type="submit"], input[type="submit"]');
    }

    document.addEventListener('submit', function (event) {
        var form = event.target;

        // Form pencarian (GET) tidak menyimpan data, jadi tidak dikunci.
        if (event.defaultPrevented || form.method.toLowerCase() !== 'post') {
            return;
        }

        // Form sudah pernah dikirim: abaikan klik berikutnya.
        if (form.dataset.terkirim === '1') {
            event.preventDefault();
            return;
        }

        form.dataset.terkirim = '1';

        // Dikunci setelah data form terbaca oleh browser.
        window.setTimeout(function () {
            tombolKirim(form).forEach(function (tombol) {
                tombol.disabled = true;
            });
        }, 0);
    });

    // Tombol dibuka lagi jika pengguna kembali dengan tombol Back.
    window.addEventListener('pageshow', function () {
        document.querySelectorAll('form[data-terkirim]').forEach(function (form) {
            delete form.dataset.terkirim;
            tombolKirim(form).forEach(function (tombol) {
                tombol.disabled = false;
            });
        });
    });
})();
