function problema_de_practica_8_17()
  % Problema de práctica 8.17 (Alexander y Sadiku, 3.ª ed., sección 8.11, p. 356): otra escalera en el suavizador.
  % RLC serie de 1 ohm, 1 H y 1 F; escalera de 8, 7, -3 y -1 V, de 1 s cada escalón.
  % Respuesta del libro: la curva de la figura 8.57 (simulación con PSpice).
  R = 1;  L = 1;  C = 1;
  alfa = R / (2 * L);
  omega_d = sqrt(1 / (L * C) - alfa^2);
  saltos = [0, 8; 1, -1; 2, -10; 3, 2; 4, 1];
  r = cell(6, 2);
  for k = 1:6
    vo = 0;
    for j = 1:size(saltos, 1)
      vo = vo + saltos(j, 2) * g(k - saltos(j, 1), alfa, omega_d);
    end
    r(k, :) = {sprintf('vo(%d s) [V]', k), vo};
  end
  imprimir(r);
end

function y = g(t, alfa, omega_d)
  % Respuesta desde el reposo a un escalón unitario aplicado en t = 0.
  if t <= 0
    y = 0;
  else
    y = 1 - exp(-alfa * t) * (cos(omega_d * t) + alfa / omega_d * sin(omega_d * t));
  end
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end
