function problema_2_20()
  % Problema 2.20 (Alexander y Sadiku, 3.ª ed., sección 2.4): una fuente controlada por la corriente de la malla.
  % LTK en la malla de la figura 2.84.
  io = 36 / (4 + 5);   % LTK: 36 = 4 io + 5 io
  printf('io = %.6g A\n', io);
end
