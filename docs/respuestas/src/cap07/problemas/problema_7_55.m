function problema_7_55()
  % Problema 7.55 (Alexander y Sadiku, 3.ª ed., sección 7.6): inductor alimentado por una fuente de tensión dependiente.
  io = -24 / (3 - 4);   % 3 io = 4 io - 24
  v0 = 4 * io;          % vP: toda en el resistor de 2 Ω
  tau = 0.5 / 2;
  printf('v, t < 0 = %.6g V\n', v0);
  printf('τ = %.6g s\n', tau);
  printf('v(0+) = %.6g V\n', v0);
  printf('v(∞) = %.6g V\n', 0);
  printf('v(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', v0, 1 / tau));
end
