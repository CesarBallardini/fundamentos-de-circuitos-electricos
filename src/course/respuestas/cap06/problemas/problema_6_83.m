function problema_6_83()
  % Problema 6.83 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un banco de capacitores de 600 V.
  % Ramas de dos capacitores de 10 µF en serie (600 V, 5 µF), en paralelo hasta 40 µF.
  por_rama = round(600 / 300);   % capacitores en serie en cada rama
  rama = 10 / por_rama;          % µF
  ramas = round(40 / rama);
  printf('capacitores = %.6g\n', por_rama * ramas);
  printf('C banco = %.6g µF\n', ramas * rama);
  printf('conexión = %s\n', sprintf('%d ramas en paralelo, cada una con %d capacitores en serie', ramas, por_rama));
end
