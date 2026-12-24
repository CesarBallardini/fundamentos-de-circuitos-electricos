function problema_de_practica_8_12()
  % Problema de práctica 8.12 (Alexander y Sadiku, 3.ª ed., sección 8.9, p. 348): un pulso en un RLC en paralelo.
  % Pulso de 12 V entre 0 y 2 s; 5 ohm; 1 mF y 2 H (i hacia abajo) a tierra.
  % Respuesta del libro: la curva de la figura 8.39 (simulación con PSpice).
  V = 12;  T = 2;  R = 5;  C = 1e-3;  L = 2;
  alfa = 1 / (2 * R * C);
  omega0 = 1 / sqrt(L * C);
  raiz = sqrt(alfa^2 - omega0^2);
  [iT, diT] = tramo(alfa, omega0, 0, 0, V / R, T);
  t = [1, 2, 3, 4];
  i = zeros(size(t));
  for k = 1:numel(t)
    if t(k) <= T
      i(k) = tramo(alfa, omega0, 0, 0, V / R, t(k));
    else
      i(k) = tramo(alfa, omega0, iT, diT, 0, t(k) - T);
    end
  end
  imprimir({'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 's1 [1/s]', -alfa + raiz; 's2 [1/s]', -alfa - raiz; ...
            'i final del pulso [A]', V / R; 'i(1 s) [A]', i(1); 'i(2 s) [A]', i(2); 'i(3 s) [A]', i(3); ...
            'i(4 s) [A]', i(4)});
end

function [i, di] = tramo(alfa, omega0, i_ini, di_ini, i_fin, t)
  % i(t) y di/dt(t) de un tramo que parte de (i_ini, di_ini) hacia i_fin (sobreamortiguado).
  raiz = sqrt(alfa^2 - omega0^2);
  s1 = -alfa + raiz;
  s2 = -alfa - raiz;
  [a1, a2] = coeficientes(alfa, omega0, i_ini - i_fin, di_ini);
  i = i_fin + a1 * exp(s1 * t) + a2 * exp(s2 * t);
  di = s1 * a1 * exp(s1 * t) + s2 * a2 * exp(s2 * t);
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
