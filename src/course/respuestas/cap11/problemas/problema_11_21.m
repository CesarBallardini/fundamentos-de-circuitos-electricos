function problema_11_21()
  % Problema 11.21 (Alexander y Sadiku, 3.ª ed., sección 11.3): resistencia de carga para la máxima potencia.
  % Nodal en m y a; Va con las fuentes es VTh, con 1 A y las fuentes pasivadas es ZTh.
  % R = |ZTh|; P = ½|VTh/(ZTh + R)|²R.
  Vs = 120 * exp(1i * deg2rad(60));      % V, pico
  Zrl = 40 + 30i; ZC = 1 / (1i * 0.1);   % Ω: 40 + j30 y -j10
  Y = [1 / 100 + 1 / Zrl + 1 / ZC, -1 / ZC;
       -1 / ZC,                     1 / ZC + 1 / 50];
  v = Y \ [Vs / 100; 2i];
  VTh = v(2);
  v = Y \ [0; 1];
  ZTh = v(2);
  R = abs(ZTh);
  printf('ZTh = %.6g%+.6gj Ω\n', real(ZTh), imag(ZTh));
  printf('R = %.6g Ω\n', R);
  printf('Pmáx = %.6g W\n', 0.5 * abs(VTh / (ZTh + R))^2 * R);
end
