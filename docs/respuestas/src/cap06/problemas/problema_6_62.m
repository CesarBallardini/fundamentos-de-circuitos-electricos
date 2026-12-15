function problema_6_62()
  % Problema 6.62 (Alexander y Sadiku, 3.ª ed., sección 6.5): inductores en serie y en paralelo.
  % Figura 6.84: el paralelo de 15 mH recibe 15/40 de v; i(0) = -100 mA; cada rama integra vp.
  vp = 15 / 40 * 12e-3;               % V, coeficiente de exp(-3t) en el paralelo
  i0 = -12e-3 / 3 / 40e-3 * 1e3;      % mA
  i1_0 = -10;                         % mA
  i2_0 = i0 - i1_0;
  a1 = vp / 3 / 20e-3 * 1e3; a2 = vp / 3 / 60e-3 * 1e3;   % mA
  printf('a) i2(0) = %.6g mA\n', i2_0);
  printf('b) i1(t) = %s mA\n', sprintf('$%g-%ge^{-3t}$', i1_0 + a1, a1));
  printf('b) i2(t) = %s mA\n', sprintf('$%g-%ge^{-3t}$', i2_0 + a2, a2));
end
