function ejemplo_4_16()
  % Ejemplo 4.16 (Alexander y Sadiku, 3.ª ed., sección 4.10, p. 157): modelo de Thevenin de una fuente medida.
  % vs = voc; RL = vL^2/pL; iL = vL/RL; Rs = (vs - vL)/iL; divisor de tensión con 8 ohm.
  % Respuesta del libro: vs = 12.4 V, Rs = 2.4 ohm; con 8 ohm, v = 9.538 V.
  vs = 12.4;            % tensión en vacío, V
  vl = 12; pl = 2;      % con la carga conectada
  rl = vl^2 / pl;
  il = vl / rl;
  rs = (vs - vl) / il;
  printf('vs = %.6g V\n', vs);
  printf('RL = %.6g Ω\n', rl);
  printf('iL = %.6g A\n', il);
  printf('Rs = %.6g Ω\n', rs);
  printf('v con 8 Ω = %.6g V\n', vs * 8 / (8 + rs));
end
