function problema_de_practica_8_15()
  % Problema de práctica 8.15 (Alexander y Sadiku, 3.ª ed., sección 8.10, p. 352): el dual de tres mallas.
  % Original: 2 A; 0.2 F (mallas 1 y 2); 5 ohm (malla 2); 4 H (mallas 2 y 3); 3 ohm (mallas 1 y 3); 20 V (malla 3).
  % Respuesta del libro: el circuito de la figura 8.51.
  Is = 2;  C02 = 0.2;  R5 = 5;  L4 = 4;  R3 = 3;  Vs = 20;
  V = Is;  Ld = C02;  G2 = R5;  Cd = L4;  G13 = R3;  I = Vs;
  [a, b, c] = polinomio(R5, C02, L4, R3);
  [ad, bd, cd] = polinomio(G2, Ld, Cd, G13);
  imprimir({'fuente de tensión [V]', V; 'inductor [H]', Ld; 'resistor del nodo 2 [Ω]', 1 / G2; ...
            'capacitor [F]', Cd; 'resistor entre los nodos 1 y 3 [Ω]', 1 / G13; 'fuente de corriente [A]', I; ...
            'α del original [Np/s]', b / (2 * a); 'α del dual [Np/s]', bd / (2 * ad); ...
            'ω0 del original [rad/s]', sqrt(c / a); 'ω0 del dual [rad/s]', sqrt(cd / ad)});
end

function [a, b, c] = polinomio(r_sola, c_compartido, l_compartido, r_compartido)
  % Coeficientes de s*det = a s^2 + b s + c para dos lazos (o dos nodos) con una rama común.
  a = r_sola * l_compartido + l_compartido * r_compartido;
  b = r_sola * r_compartido + l_compartido / c_compartido;
  c = r_compartido / c_compartido;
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
