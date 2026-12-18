function problema_7_10()
  % Problema 7.10 (Alexander y Sadiku, 3.ª ed., sección 7.2): descarga de 20 µF hasta un tercio.
  vo0 = 36 * 3e3 / (9e3 + 3e3);
  tau = 3e3 * 20e-6;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', 0);
  printf('vo(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', vo0, 1 / tau));
  printf('t a un tercio = %.6g ms\n', tau * log(3) * 1e3);
end
