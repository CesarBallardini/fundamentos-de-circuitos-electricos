function ejemplo_8_10()
  % Ejemplo 8.10 (Alexander y Sadiku, 3.ª ed., sección 8.7, pp. 341–343): dos inductores.
  % 7u(t) V, 3 ohm y 1/2 H hasta vo; 1 ohm y 1/5 H de vo a tierra.
  % Respuesta del libro: vo(t) = 2(e^(-3t) - e^(-10t)) V; i1(inf) = 7/3 A.
  Vs = 7;  R1 = 3;  L1 = 0.5;  R2 = 1;  L2 = 0.2;
  a2 = L1 * L2;                     % determinante de las ecuaciones de lazo
  a1 = (R1 + R2) * L2 + R2 * L1;
  a0 = (R1 + R2) * R2 - R2^2;
  raiz = sqrt(a1^2 - 4 * a2 * a0);
  s1 = (-a1 + raiz) / (2 * a2);  s2 = (-a1 - raiz) / (2 * a2);
  vo0 = R2 * (0 - 0);
  dvo0 = R2 * ((Vs - vo0) / L1 - vo0 / L2);
  a = (dvo0 - s2 * vo0) / (s1 - s2);
  imprimir({'s1 [1/s]', s1; 's2 [1/s]', s2; 'vo(0+) [V]', vo0; 'dvo/dt(0+) [V/s]', dvo0; 'vo(∞) [V]', 0; ...
            'A [V]', a; 'B [V]', vo0 - a; 'i1(∞) [A]', Vs / R1});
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
