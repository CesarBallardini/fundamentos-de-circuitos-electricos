function problema_2_63()
  % Problema 2.63 (Alexander y Sadiku, 3.ª ed., sección 2.8): resistor en derivación de un amperímetro.
  % En paralelo con el medidor: misma tensión (0.2 V); la derivación lleva el resto de la corriente.
  v = 2e-3 * 100;          % tensión a plena escala, V
  i_derivacion = 5 - 2e-3;
  printf('R derivación = %.6g Ω\n', v / i_derivacion);
  printf('p derivación = %.6g W\n', v * i_derivacion);
end
