function problema_4_28()
  % Problema 4.28 (Alexander y Sadiku, 3.ª ed., sección 4.4): fuente de corriente controlada por Vo.
  % Vo/3 con 3 ohm pasa a una fuente Vo = 4 Io en serie; LTK: 8 = 8 Io - 4 Io.
  io = 8 / (1 + 4 + 3 - 4);
  printf('Io = %.6g A\n', io);
end
