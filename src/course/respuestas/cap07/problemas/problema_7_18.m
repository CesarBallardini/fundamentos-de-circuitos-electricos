function problema_7_18()
  % Problema 7.18 (Alexander y Sadiku, 3.ª ed., sección 7.3): respuesta natural de un RL con dos resistores.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  i0 = 1;
  R = par([2, 3]);
  tau = 0.4 / R;
  vo0 = R * i0;
  k = 1 / tau;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', 0);
  printf('vo(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', vo0, k));
  printf('i(t) = %s A\n', sprintf('$e^{-%.4gt}$', k));
end
