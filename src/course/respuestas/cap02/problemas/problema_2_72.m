function problema_2_72()
  % Problema 2.72 (Alexander y Sadiku, 3.ª ed., sección 2.8): un puente simétrico.
  % Puente simétrico (sin corriente en el 2 Ω); divisor (figura 2.132).
  r_puente = 1 / (1/(1 + 1) + 1/(1 + 1));   % el 2 Ω central no conduce
  printf('Vo = %.6g V\n', 10 * r_puente / (1 + r_puente));
end
