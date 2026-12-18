function ejemplo_8_17()
  % Ejemplo 8.17 (Alexander y Sadiku, 3.ª ed., sección 8.11, pp. 355–356): un circuito suavizador.
  % Escalera de 4, 10, -2 y 0 V (un segundo cada escalón) en un RLC serie de 1 ohm, 1 H y 1 F.
  % Respuesta del libro: la curva de PSpice; los valores en 1, 2, 3 y 4 s son los del cálculo exacto.
  R = 1;  L = 1;  C = 1;
  alfa = R / (2 * L);
  omega_d = sqrt(1 / (L * C) - alfa^2);
  saltos = [0, 4; 1, 6; 2, -12; 3, 2];   % instante en s, salto de la escalera en V
  r = cell(4, 2);
  for t = 1:4
    vo = 0;
    for k = 1:rows(saltos)
      vo = vo + saltos(k, 2) * respuesta_escalon(t - saltos(k, 1), alfa, omega_d);
    end
    r(t, :) = {sprintf('vo(%d s) [V]', t), vo};
  end
  imprimir(r);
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

function s = respuesta_escalon(t, alfa, omega_d)
  % Tensión del capacitor de un RLC serie ante un escalón unitario en t = 0, desde el reposo.
  if t <= 0
    s = 0;
  else
    s = 1 - exp(-alfa * t) * (cos(omega_d * t) + alfa / omega_d * sin(omega_d * t));
  end
end
