function problema_11_15()
  % Problema 11.15 (Alexander y Sadiku, 3.ª ed., sección 11.3): máxima transferencia con una fuente controlada.
  % Nodal en b y c con la fuente 2Vb entrando a c; VTh y ZTh de la misma matriz; ZL = ZTh*.
  Vs = 12;                    % V, pico
  ZL = 1i; ZC = 1 / 1i;       % Ω: j1 y -j1
  Y = [1 + 1 / ZL + 1 / ZC, -1 / ZC;
       -1 / ZC - 2,          1 / ZC];
  v = Y \ [Vs; 0];
  VTh = v(2);
  v = Y \ [0; 1];
  ZTh = v(2);
  printf('ZTh = %.6g%+.6gj Ω\n', real(ZTh), imag(ZTh));
  printf('ZL = %.6g%+.6gj Ω\n', real(conj(ZTh)), imag(conj(ZTh)));
  printf('Pmáx = %.6g W\n', abs(VTh)^2 / (8 * real(ZTh)));
end
