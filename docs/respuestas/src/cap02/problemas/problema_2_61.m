function problema_2_61()
  % Problema 2.61 (Alexander y Sadiku, 3.ª ed., sección 2.8): el par de lámparas más barato.
  % Seis pares posibles: I = sqrt(70/(Rx || Ry)) entre 1.14 y 1.26 A; se elige el más barato.
  nombres = {'R1', 'R2', 'R3'};
  R = [80 90 100];           % Ω
  costo = [0.60 0.90 0.75];  % USD
  mejor_costo = Inf;
  for x = 1:3
    for y = x:3
      Rp = 1 / (1 / R(x) + 1 / R(y));
      i = sqrt(70 / Rp);
      if abs(i - 1.2) <= 0.05 * 1.2 && costo(x) + costo(y) < mejor_costo
        mejor_costo = costo(x) + costo(y);
        mejor_i = i;
        eleccion = [nombres{x} ' y ' nombres{y}];
      end
    end
  end
  printf('lámparas = %s\n', eleccion);
  printf('I = %.6g A\n', mejor_i);
  printf('costo = %.6g USD\n', mejor_costo);
end
