function problema_11_20()
  % Problema 11.20 (Alexander y Sadiku, 3.ª ed., sección 11.3): resistencia de carga con una fuente controlada.
  % Incógnitas Vb e Io con Vc = Vb − 4Io: Io = (Vs − Vb)/40 y LCK en b y c (1 A en c para ZTh).
  % RL = |ZTh|; P = ½|VTh/(ZTh + RL)|²RL.
  ZL = 20i; ZC = 1 / (1i * 0.1);   % Ω: j20 y -j10
  Y = [1 / 40,                     1;
       1 / ZL + 1 / ZC + 1 / ZC,  -4 / ZC - 1];
  x = Y \ [120 / 40; 0];
  VTh = x(1) - 4 * x(2);
  x = Y \ [0; 1];
  ZTh = x(1) - 4 * x(2);
  RL = abs(ZTh);
  printf('ZTh = %.6g%+.6gj Ω\n', real(ZTh), imag(ZTh));
  printf('RL = %.6g Ω\n', RL);
  printf('Pmáx = %.6g W\n', 0.5 * abs(VTh / (ZTh + RL))^2 * RL);
end
