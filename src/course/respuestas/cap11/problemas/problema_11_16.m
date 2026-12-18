function problema_11_16()
  % Problema 11.16 (Alexander y Sadiku, 3.ª ed., sección 11.3): máxima transferencia con una fuente controlada.
  % Nodal en b y c con la fuente 0.5vo de b a c; VTh y ZTh de la misma matriz; ZL = ZTh*.
  Vs = 10; omega = 4;                              % V (pico), rad/s
  ZC = 1 / (1i * omega / 20); ZL = 1i * omega;     % Ω: -j5 y j4
  Y = [1 / 2 + 1 / ZC + 1 / 4 + 0.5, -1 / 4;
       -1 / 4 - 0.5,                   1 / 4 + 1 / ZL];
  v = Y \ [Vs / 2; 0];
  VTh = v(2);
  v = Y \ [0; 1];
  ZTh = v(2);
  printf('ZTh = %.6g%+.6gj Ω\n', real(ZTh), imag(ZTh));
  printf('ZL = %.6g%+.6gj Ω\n', real(conj(ZTh)), imag(conj(ZTh)));
  printf('Pmáx = %.6g W\n', abs(VTh)^2 / (8 * real(ZTh)));
end
