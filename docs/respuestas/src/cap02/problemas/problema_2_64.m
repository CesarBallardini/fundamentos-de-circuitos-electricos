function problema_2_64()
  % Problema 2.64 (Alexander y Sadiku, 3.ª ed., sección 2.8): un potenciómetro que regula la corriente.
  % Con Rx = 0 circula la corriente máxima; con Rx al máximo, la mínima (figura 2.126).
  R = 110 / 10;   % corriente máxima con Rx = 0
  printf('R = %.6g Ω\n', R);
  printf('Rx = %.6g Ω\n', 110 / 1 - R);
end
