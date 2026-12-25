function problema_de_practica_13_16()
  % Problema de práctica 13.16 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 594): acoplar una carga de 100 Ω.
  % Rs = 2.5 kOhm (el enunciado dice 2.5 ohm: errata); n^2 = RL/Rs, V1 = Vs/2, VL = n V1.
  % Respuesta del libro: n = 0.2, VL = 3 V.
  Vs = 30; Rs = 2.5e3; RL = 100;
  n = sqrt(RL / Rs);
  Zent = RL / n^2;
  V1 = Vs * Zent / (Rs + Zent);
  VL = n * V1;
  n2 = sqrt(RL / 2.5);
  printf('n = %.6g\n', n);
  printf('Zent = %.6g Ω\n', Zent);
  printf('V1 = %.6g V\n', V1);
  printf('VL = %.6g V\n', VL);
  printf('P carga = %.6g mW\n', VL^2 / RL * 1000);
  printf('Pmáx = Vs²/(4 Rs) = %.6g mW\n', Vs^2 / (4 * Rs) * 1000);
  printf('P primario = %.6g mW\n', V1^2 / Zent * 1000);
  printf('n con Rs = 2.5 Ω = %.6g\n', n2);
  printf('VL con Rs = 2.5 Ω = %.6g V\n', n2 * Vs / 2);
end
