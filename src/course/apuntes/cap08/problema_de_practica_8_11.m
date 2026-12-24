function problema_de_practica_8_11()
  % Problema de práctica 8.11 (Alexander y Sadiku, 3.ª ed., sección 8.8, p. 346): dos etapas RC y un seguidor.
  % vs = 4u(t) V; R1 = R2 = 10 kohm; C1 = 20 uF; C2 = 100 uF.
  % Respuesta del libro: vo(t) = 4 - 5e^(-t) + e^(-5t) V, t > 0.
  Vs = 4;  R1 = 10e3;  R2 = 10e3;  C1 = 20e-6;  C2 = 100e-6;
  tau1 = R1 * C1;
  tau2 = R2 * C2;
  alfa = (tau1 + tau2) / (2 * tau1 * tau2);
  omega0 = 1 / sqrt(tau1 * tau2);
  raiz = sqrt(alfa^2 - omega0^2);
  vo0 = 0;  dvo0 = 0;  vo_inf = Vs;
  [a1, a2] = coeficientes(alfa, omega0, vo0 - vo_inf, dvo0);
  imprimir({'τ1 [s]', tau1; 'τ2 [s]', tau2; 'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; ...
            's1 [1/s]', -alfa + raiz; 's2 [1/s]', -alfa - raiz; 'vo(∞) [V]', vo_inf; 'A1 [V]', a1; 'A2 [V]', a2; ...
            'vo(1 s) [V]', vo_inf + valor(alfa, omega0, a1, a2, 1)});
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
