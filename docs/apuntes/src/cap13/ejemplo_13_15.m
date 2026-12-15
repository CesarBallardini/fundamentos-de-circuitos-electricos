function ejemplo_13_15()
  % Ejemplo 13.15 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 593): el transformador no deja pasar la cd.
  % Superposición: la cd no pasa (vL1 = 0) y la ca llega como n x 120 V.
  % Respuesta del libro: vL1 = 0 y VL2 = 40 V.
  n = 1 / 3;
  vL1 = 0;   % cd: sin flujo variable no hay tensión inducida
  printf('vL1 (cd) = %.6g V\n', vL1);
  printf('VL2 (ca) = %.6g V\n', n * 120);
end
