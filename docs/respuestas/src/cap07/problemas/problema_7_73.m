function problema_7_73()
  % Problema 7.73 (Alexander y Sadiku, 3.ª ed., sección 7.7): inversor con un RC serie en la entrada.
  R1 = 10e3; C = 20e-6; Rf = 20e3; v0 = 1; vs = 4;
  tau = R1 * C;
  vo0 = -Rf * (vs - v0) / R1;
  k = 1 / tau;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', 0);
  printf('vo(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', vo0, k));
  printf('v(t) = %s V\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', vs, vs - v0, k));
end
