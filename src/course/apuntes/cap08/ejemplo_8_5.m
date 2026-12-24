function ejemplo_8_5()
  % Ejemplo 8.5 (Alexander y Sadiku, 3.ª ed., sección 8.4, pp. 328–329): un RLC paralelo con tres resistores.
  % RLC paralelo sin fuente, L = 1 H, C = 10 mF, v(0) = 5 V, i(0) = 0, con R = 1.923, 5 y 6.25 ohm.
  % Respuesta del libro: -0.2083e^(-2t) + 5.208e^(-50t); (5 - 50t)e^(-10t); (5 cos 6t - 6.667 sen 6t)e^(-8t) V.
  L = 1;  C = 10e-3;  v0 = 5;  i0 = 0;
  omega0 = 1 / sqrt(L * C);
  casos = {1.923, 'A', 'V'; 5, 'A', 'V/s'; 6.25, 'B', 'V'};
  r = cell(0, 2);
  for k = 1:3
    R = casos{k, 1};
    alfa = 1 / (2 * R * C);
    dv0 = -(v0 + R * i0) / (R * C);   % (8.38)
    [c1, c2] = coeficientes(alfa, omega0, v0, dv0);
    r(end + 1, :) = {sprintf('%s1 (R = %g Ω) [V]', casos{k, 2}, R), c1};
    r(end + 1, :) = {sprintf('%s2 (R = %g Ω) [%s]', casos{k, 2}, R, casos{k, 3}), c2};
    r(end + 1, :) = {sprintf('v(0.05 s) (R = %g Ω) [V]', R), valor(alfa, omega0, c1, c2, 0.05)};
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
    x = (c1 + c2 * t) * exp(-alfa * t);
  elseif alfa > omega0
    raiz = sqrt(alfa^2 - omega0^2);
    x = c1 * exp((-alfa + raiz) * t) + c2 * exp((-alfa - raiz) * t);
  else
    omega_d = sqrt(omega0^2 - alfa^2);
    x = exp(-alfa * t) * (c1 * cos(omega_d * t) + c2 * sin(omega_d * t));
  end
end
