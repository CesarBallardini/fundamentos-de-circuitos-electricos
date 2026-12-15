function ejemplo_8_2()
  % Ejemplo 8.2 (Alexander y Sadiku, 3.ª ed., sección 8.2, pp. 317–319): tres variables y sus derivadas.
  % 3u(t) A con 2 ohm (vR); 4 ohm hasta b; de b a tierra, 1/2 F en serie con 20 V, y 0.6 H.
  % Respuesta del libro: iL(0+) = 0, vC(0+) = -20 V, vR(0+) = 4 V; derivadas 0, 2 V/s y 2/3 V/s;
  % iL(inf) = 1 A, vC(inf) = -20 V, vR(inf) = 4 V.
  i_s = 3;  R1 = 2;  R2 = 4;  C = 0.5;  L = 0.6;  Vf = 20;
  il0 = 0;  vc0 = -Vf;                         % t < 0
  vb0 = vc0 + Vf;                              % t = 0+
  vr0 = (i_s + vb0 / R2) / (1 / R1 + 1 / R2);
  ic0 = (vr0 - vb0) / R2 - il0;
  dil0 = vb0 / L;
  dvc0 = ic0 / C;
  dvr0 = (dvc0 / R2) / (1 / R1 + 1 / R2);
  vr_inf = i_s * R1 * R2 / (R1 + R2);          % t -> inf
  imprimir({'iL(0+) [A]', il0; 'vC(0+) [V]', vc0; 'vR(0+) [V]', vr0; 'diL/dt(0+) [A/s]', dil0; ...
            'dvC/dt(0+) [V/s]', dvc0; 'dvR/dt(0+) [V/s]', dvr0; 'iL(∞) [A]', vr_inf / R2; 'vC(∞) [V]', -Vf; ...
            'vR(∞) [V]', vr_inf});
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
