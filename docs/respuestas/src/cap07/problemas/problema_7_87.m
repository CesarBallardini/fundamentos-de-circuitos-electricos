function problema_7_87()
  % Problema 7.87 (Alexander y Sadiku, 3.ª ed., sección 7.9): resistor de descarga de la bobina de un motor.
  i0 = 120 / 100;
  tau = 50 / (100 + 400);
  printf('τ = %.6g s\n', tau);
  printf('i 400 Ω en 100 ms = %.6g A\n', i0 * exp(-0.1 / tau));
end
