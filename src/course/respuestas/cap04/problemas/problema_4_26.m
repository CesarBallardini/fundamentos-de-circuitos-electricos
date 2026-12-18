function problema_4_26()
  % Problema 4.26 (Alexander y Sadiku, 3.ª ed., sección 4.4): corriente io con dos transformaciones.
  % 6 A con 2 ohm -> 12 V; 3 A con 5 ohm -> 15 V; LTK en el lazo con la fuente de 20 V.
  io = (12 + 15 - 20) / (2 + 5 + 4);
  printf('io = %.6g A\n', io);
end
