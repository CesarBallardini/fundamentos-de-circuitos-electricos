function ejemplo_19_9()
  % Ejemplo 19.9 (Alexander y Sadiku, 3.ª ed., sección 19.5, p. 866): potencia máxima con los parámetros de transmisión.
  A = 4; B = 20; C = 0.1; D = 2;
  Vs = 50; Zs = 10;
  ZTh = (D * Zs + B) / (C * Zs + A);
  VTh = Vs / (A + C * Zs);
  printf('RL = ZTh = %.6g Ω\n', real(ZTh));
  printf('VTh = %.6g V\n', real(VTh));
  printf('Pmáx = %.6g W\n', real(VTh^2 / (4 * ZTh)));
end
