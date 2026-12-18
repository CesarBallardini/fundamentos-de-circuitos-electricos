function problema_12_41()
  % Problema 12.41 (Alexander y Sadiku, 3.ª ed., sección 12.7): corriente de línea de una delta de 5 kW.
  % IL = P/(sqrt(3) VL fp).
  printf('IL = %.6g A\n', 5000 / (sqrt(3) * 400 * 0.8));
end
