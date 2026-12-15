function problema_11_19()
  % Problema 11.19 (Alexander y Sadiku, 3.ª ed., sección 11.3): resistencia de carga para la máxima potencia.
  % VTh = Is·[6 || (3 + j1)]; ZTh = −j2 + 6 || (3 + j1); R = |ZTh|; P = ½|VTh/(ZTh + R)|²R.
  Is = 4;                            % A, pico
  Zp = 6 * (3 + 1i) / (6 + 3 + 1i);  % 6 Ω || (3 + j1) Ω
  VTh = Is * Zp;
  ZTh = -2i + Zp;
  R = abs(ZTh);
  printf('ZTh = %.6g%+.6gj Ω\n', real(ZTh), imag(ZTh));
  printf('R = %.6g Ω\n', R);
  printf('Pmáx = %.6g W\n', 0.5 * abs(VTh / (ZTh + R))^2 * R);
end
