function problema_7_69()
  % Problema 7.69 (Alexander y Sadiku, 3.ª ed., sección 7.7): inversor con realimentación RC al conectar 4 V.
  Rf = 20e3 + 100e3; C = 25e-3;
  vo_inf = -Rf / 10e3 * 4;
  tau = Rf * C;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', 0);
  printf('vo(∞) = %.6g V\n', vo_inf);
  printf('vo(t) = %s V\n', sprintf('$%.4g + %.4ge^{-t/%.4g}$', vo_inf, -vo_inf, tau));
end
