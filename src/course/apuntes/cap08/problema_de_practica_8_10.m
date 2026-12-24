function problema_de_practica_8_10()
  % Problema de práctica 8.10 (Alexander y Sadiku, 3.ª ed., sección 8.7, p. 343): dos capacitores y dos resistores.
  % 5u(t) V, 1 ohm, 1/2 F en v1, 1 ohm (vo) y 1/3 F en v2.
  % Respuesta del libro: vo(t) = 2(e^(-t) - e^(-6t)) V, t > 0.
  Vs = 5;  R1 = 1;  C1 = 0.5;  R2 = 1;  C2 = 1 / 3;
  a = C1 * C2;
  b = (1 / R1 + 1 / R2) * C2 + C1 / R2;
  c = (1 / R1 + 1 / R2) / R2 - 1 / R2^2;
  s = sort(roots([a, b, c]), 'descend');
  alfa = b / (2 * a);
  omega0 = sqrt(c / a);
  vo0 = 0;
  dvo0 = Vs / (R1 * C1);
  [k1, k2] = coeficientes(alfa, omega0, vo0, dvo0);
  imprimir({'s1 [1/s]', s(1); 's2 [1/s]', s(2); 'vo(0+) [V]', vo0; 'dvo/dt(0+) [V/s]', dvo0; ...
            'A [V]', k1; 'B [V]', k2; 'vo(0.5 s) [V]', valor(alfa, omega0, k1, k2, 0.5); ...
            'vo(2 s) [V]', valor(alfa, omega0, k1, k2, 2)});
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

function [c1, c2] = coeficientes(alfa, omega0, x0, dx0)
  % Coeficientes de x(t) - x(inf), con x0 y dx0 su valor y su derivada en 0+.
  % Sobreamortiguado: A1 e^(s1 t) + A2 e^(s2 t), con s1 la raíz lenta; crítico: (A1 + A2 t) e^(-alfa t);
  % subamortiguado: (B1 cos(wd t) + B2 sin(wd t)) e^(-alfa t).
  if abs(alfa - omega0) <= 1e-9 * omega0
    c1 = x0;
    c2 = dx0 + alfa * x0;
  elseif alfa > omega0
    raiz = sqrt(alfa^2 - omega0^2);
    s1 = -alfa + raiz;
    s2 = -alfa - raiz;
    c1 = (dx0 - s2 * x0) / (s1 - s2);
    c2 = x0 - c1;
  else
    omega_d = sqrt(omega0^2 - alfa^2);
    c1 = x0;
    c2 = (dx0 + alfa * x0) / omega_d;
  end
end

function x = valor(alfa, omega0, c1, c2, t)
  % x(t) - x(inf) con los coeficientes de coeficientes(), en el instante t.
  if abs(alfa - omega0) <= 1e-9 * omega0
    x = (c1 + c2 * t) .* exp(-alfa * t);
  elseif alfa > omega0
    raiz = sqrt(alfa^2 - omega0^2);
    x = c1 * exp((-alfa + raiz) * t) + c2 * exp((-alfa - raiz) * t);
  else
    omega_d = sqrt(omega0^2 - alfa^2);
    x = exp(-alfa * t) .* (c1 * cos(omega_d * t) + c2 * sin(omega_d * t));
  end
end
