function problema_de_practica_8_13()
  % Problema de práctica 8.13 (Alexander y Sadiku, 3.ª ed., sección 8.9, p. 349): el problema 8.7 simulado.
  % Figura 8.21: v(0) = 8 V, dv(0+)/dt = 0, v(inf) = 10 V; RLC serie de 10 ohm, 2.5 H y 1/40 F.
  % Respuesta del libro: la curva de la figura 8.43 (simulación con PSpice entre 0 y 2 s).
  v0 = 8;  v_inf = 10;  L = 2.5;  R = 10;  C = 1 / 40;
  alfa = R / (2 * L);
  omega0 = 1 / sqrt(L * C);
  omega_d = sqrt(omega0^2 - alfa^2);
  [a, b] = coeficientes(alfa, omega0, v0 - v_inf, 0);
  t_max = pi / omega_d;
  imprimir({'t del máximo [s]', t_max; 'v máxima [V]', v_inf + valor(alfa, omega0, a, b, t_max); ...
            'v(0.5 s) [V]', v_inf + valor(alfa, omega0, a, b, 0.5); 'v(2 s) [V]', v_inf + valor(alfa, omega0, a, b, 2)});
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
