function problema_14_60()
  % Problema 14.60 (Alexander y Sadiku, 3.ª ed., sección 14.8): pasaaltas de primer orden con ganancia 10.
  % H = K·s/(s + ωc) con K = 10 y ωc = 50 rad/s.
  K = 10;
  wc = 50;
  printf('H(s) = %s\n', sprintf('$\\frac{%gs}{s + %g}$', K, wc));
end
