function problema_de_practica_4_16()
  % Problema de práctica 4.16 (Alexander y Sadiku, 3.ª ed., sección 4.10, pp. 157–158): el modelo de un amplificador.
  % vs = voc = 9 V; con 20 Ω, vL = 8 V: iL = 8/20 y Rs = (vs − vL)/iL; después, el divisor con 10 Ω.
  % Respuesta del libro: 7.2 V.
  vs = 9;
  iL = 8 / 20;
  Rs = (vs - 8) / iL;
  printf('vs = %.6g V\n', vs);
  printf('iL con 20 Ω = %.6g A\n', iL);
  printf('Rs = %.6g Ω\n', Rs);
  printf('vL con 20 Ω = %.6g V\n', vs * 20 / (Rs + 20));
  printf('v con 10 Ω = %.6g V\n', vs * 10 / (Rs + 10));
end
