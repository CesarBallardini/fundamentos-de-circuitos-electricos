function problema_11_17()
  % Problema 11.17 (Alexander y Sadiku, 3.ª ed., sección 11.3): carga en la diagonal de un puente.
  % Nodal en l, t y r: con la fuente, VTh = Vl − Vr; con 1 A de r a l (por fuera), ZTh = Vl − Vr.
  % ZTh se redondea a 1e-9 Ω para quitar el residuo de su parte imaginaria.
  ZC = 1 / (1i * 0.1); ZL = 20i;   % Ω: -j10 y j20
  Y = [1 / ZC + 1 / 40, -1 / ZC,          0;
       -1 / ZC,          1 / ZC + 1 / 30, -1 / 30;
       0,               -1 / 30,           1 / 30 + 1 / ZL];
  v = Y \ [0; 5i; 0];
  VTh = v(1) - v(3);
  v = Y \ [1; 0; -1];
  z = v(1) - v(3);
  ZTh = complex(round(real(z) * 1e9) / 1e9 + 0, round(imag(z) * 1e9) / 1e9 + 0);   % quita el residuo
  ZL_carga = complex(real(ZTh), 0 - imag(ZTh));
  printf('ZTh = %.6g%+.6gj Ω\n', real(ZTh), imag(ZTh));
  printf('ZL = %.6g%+.6gj Ω\n', real(ZL_carga), imag(ZL_carga));
  printf('Pmáx = %.6g W\n', abs(VTh)^2 / (8 * real(ZTh)));
end
