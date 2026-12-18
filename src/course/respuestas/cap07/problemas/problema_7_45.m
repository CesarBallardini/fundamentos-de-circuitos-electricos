function problema_7_45()
  % Problema 7.45 (Alexander y Sadiku, 3.ª ed., sección 7.5): capacitor con valor inicial y un Thevenin.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  VTh = 6 * 40 / (20e3 + 40);
  RTh = 10e3 + par([20e3, 40]);
  tau = RTh * 3e-6;
  vo0 = 1;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', VTh);
  printf('vo(t) = %s V\n', sprintf('$%.4g + %.4ge^{-%.4gt}$', VTh, vo0 - VTh, 1 / tau));
end
